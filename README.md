# 📚 StudyBuddy – AI-Powered Learning Assistant

An AI-powered learning assistant built with Python, LangChain, and Large Language Models (LLMs). StudyBuddy helps students understand topics, revise concepts, generate flashcards and quizzes, and summarize study materials.

## 🚀 Project Overview

StudyBuddy is a personal AI study companion designed to make learning easier and more interactive.

### ✨ Features

- AI-powered topic explanations
- Multiple AI teaching personalities
- Study and revision chains
- Structured flashcard generation
- Multiple-choice quiz generation
- PDF text extraction and summarization
- Streamlit-based interactive interface
- PDF, TXT, and web document loading experiments
- Document chunking and text embeddings
- Semantic similarity using cosine similarity

## 📅 14-Day AI Challenge Progress

### ✅ Day 1 – AI Fundamentals
- Learned AI, Machine Learning, Deep Learning, and Generative AI.
- Explored AI hallucinations.
- Created the GitHub repository.
- Documented AI fundamentals.

### ✅ Day 2 – Connect to an LLM
- Connected to the Gemini API.
- Used environment variables to protect API keys.
- Experimented with system prompts.
- Tested different AI personalities.

### ✅ Day 3 – Compare LLM Providers
- Explored Groq and Ollama.
- Compared model speed and response quality.
- Built a reusable LLM wrapper.
- Selected Ollama for local model execution.

### ✅ Day 4 – LangChain Basics
- Learned LangChain fundamentals.
- Created explanation, revision, and study chains.
- Used reusable LCEL pipelines.
- Tested different academic topics.

### ✅ Day 5 – Structured Outputs
- Implemented Pydantic schemas.
- Generated five structured flashcards.
- Generated three multiple-choice questions.
- Tested quiz scoring.

### ✅ Day 6 – PDF Summarization
- Installed and explored PyPDF.
- Extracted text from PDF documents.
- Built a PDF summarization function.
- Tested summarization using study materials.

### ✅ Day 7 – Streamlit Interface
- Created an interactive Streamlit application.
- Added chat functionality and conversation history.
- Integrated topic explanations and flashcards.
- Added different teaching personalities.

### ✅ Day 8 – Document Loaders and Summarization
- Loaded PDF, TXT, and web documents.
- Explored Stuff and Map-Reduce summarization approaches.
- Created reusable document loading functionality.
- Integrated a study notes summarization feature into Streamlit.

### ✅ Day 9 – Text Splitting and Embeddings
- Experimented with chunk sizes of 300, 1000, and 2000 characters.
- Compared document chunk counts.
- Generated embeddings using `all-MiniLM-L6-v2`.
- Calculated cosine similarity between six sentences.
- Implemented reusable document splitting and embedding functions.
- Selected 1000 characters as the initial chunk size.

## 🛠️ Technologies Used

| Category | Technologies |
|---|---|
| Language | Python |
| LLM Providers | Gemini, Groq, Ollama |
| Local Model | Qwen 2.5 1.5B |
| AI Framework | LangChain |
| Structured Outputs | Pydantic |
| Embeddings | Sentence Transformers |
| Embedding Model | all-MiniLM-L6-v2 |
| Document Processing | PyPDF, LangChain Community |
| Similarity | NumPy |
| User Interface | Streamlit |
| Environment Management | Python Virtual Environment, dotenv |
| Version Control | Git and GitHub |

## 📂 Project Structure

```text
studybuddy-14days/
│
├── app.py
├── main.py
├── day06_main.py
├── day08_loader_test.py
├── day08_chain_test.py
├── day09_embedding_test.py
├── day09_kb_test.py
│
├── studybuddy/
│   ├── __init__.py
│   ├── llm.py
│   ├── chains.py
│   ├── schemas.py
│   ├── pdf_reader.py
│   ├── loaders.py
│   └── kb.py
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
│   ├── day08.md
│   └── day09.md
│
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Sallavuddin-Bongu/studybuddy-14days.git
cd studybuddy-14days
```

### 2. Create Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate Virtual Environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file and configure the required API keys and provider settings.

Never commit your `.env` file or expose API keys publicly.

### 6. Run the Streamlit Application

```bash
python -m streamlit run app.py
```

## 🧠 Day 9 Embedding Experiment

**Embedding model:** `all-MiniLM-L6-v2`

**Embedding dimensions:** 384

Example cosine similarity results:

| Sentence Pair | Similarity |
|---|---:|
| Machine Learning vs Deep Learning | 0.6323 |
| AI vs Machine Learning | 0.5964 |
| AI vs Deep Learning | 0.4796 |
| Apples vs Football | 0.0073 |

Related AI sentences generally achieved higher similarity scores than unrelated sentences.

## 🎯 Project Goal

To build a practical AI-powered learning assistant that combines LLMs, document processing, structured outputs, embeddings, and semantic search to improve the student learning experience.

## 📈 Challenge Progress

**9 / 14 Days Completed**

Five more days of development and learning remain!

## 👨‍💻 Developer

**B. Sallavuddin**

GitHub: [Sallavuddin-Bongu](https://github.com/Sallavuddin-Bongu)

Project Repository: [StudyBuddy – 14 Days AI Challenge](https://github.com/Sallavuddin-Bongu/studybuddy-14days)

---

*Built with curiosity, consistency, and a passion for AI.*