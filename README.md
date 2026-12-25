# StudyBuddy – AI-Powered Learning Assistant

An AI-powered learning assistant built as part of a 14-Day AI Challenge. StudyBuddy helps students understand concepts, generate revision notes, create flashcards, and practice quizzes using Large Language Models (LLMs).

## Project Overview

StudyBuddy aims to make learning easier through AI-powered features:

- Explain complex topics in simple language.
- Generate concise revision notes.
- Create flashcards for active recall.
- Generate multiple-choice quizzes.
- Support different learning levels.
- Help students revise efficiently.

## Technologies Used

- Python
- LangChain
- LangChain Core
- Pydantic
- Groq API
- Ollama
- Qwen 2.5 (1.5B)
- Google Gemini API
- python-dotenv

## 14-Day Challenge Progress

### Day 1 – Understanding Generative AI

**Topics learned:**
- Artificial Intelligence (AI)
- Machine Learning (ML)
- Deep Learning (DL)
- Generative AI
- AI hallucinations

**Tasks completed:**
- Created an AI/ML/DL/GenAI relationship diagram.
- Tested an AI hallucination example.
- Created the GitHub repository.
- Documented learning resources.

### Day 2 – Connecting to an LLM

**Topics learned:**
- Large Language Models (LLMs)
- API integration
- System prompts
- Temperature and model behavior
- Environment variables

**Tasks completed:**
- Connected StudyBuddy to Google Gemini.
- Configured API keys using `.env`.
- Created `.env.example`.
- Added `.gitignore`.
- Tested different AI personalities:
  - Patient Teacher
  - Strict Examiner
  - Cricket Friend

### Day 3 – Comparing LLM Providers

**Topics learned:**
- Cloud-based LLMs
- Local LLMs
- Model performance
- Response quality and latency

**Tasks completed:**
- Integrated Groq.
- Installed and tested Ollama.
- Downloaded Qwen 2.5 (1.5B).
- Created a reusable LLM wrapper.
- Compared different models.

**Benchmark Results**

| Model | Average Response Time | Quality Rating |
|---|---:|---:|
| Groq Large – GPT-OSS 120B | 2.09 seconds | 5/5 |
| Groq Small – GPT-OSS 20B | 1.53 seconds | 5/5 |
| Ollama – Qwen 2.5 (1.5B) | 26.52 seconds | 4/5 |

*Quality ratings are based on my own testing.*

### Day 4 – Building LLM Chains

**Topics learned:**
- LangChain
- Prompt templates
- RunnableLambda
- RunnablePassthrough
- Sequential workflows
- Chains vs Agents

**Tasks completed:**
- Created `explain_chain`.
- Created `revision_chain`.
- Combined them into `study_chain`.
- Tested the chains with:
  - Neural Networks
  - Operating Systems
  - Database Management Systems

### Day 5 – Structured Outputs: Flashcards and Quiz Generation

**Topics learned:**
- Structured AI outputs
- Pydantic models
- JSON validation
- Flashcard generation
- Quiz generation

**Tasks completed:**
- Created Pydantic schemas for flashcards and quizzes.
- Generated exactly five flashcards for a given topic.
- Generated three multiple-choice questions.
- Added four options to each question.
- Validated the correct answer index between 0 and 3.
- Built an interactive terminal quiz.
- Implemented automatic score calculation.

**Day 5 Test Result**

| Feature | Result |
|---|---|
| Flashcards generated | 5 |
| Quiz questions generated | 3 |
| Options per question | 4 |
| Terminal quiz | Successful |
| Score tracking | Successful |

## Project Structure

```text
studybuddy-14days/
│
├── daily/
│   ├── day01.md
│   ├── day02.md
│   ├── day03.md
│   ├── day04.md
│   └── day05.md
│
├── studybuddy/
│   ├── __init__.py
│   ├── llm.py
│   ├── chains.py
│   └── schemas.py
│
├── data/
│   └── sources.md
│
├── main.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Sallavuddin-Bongu/studybuddy-14days.git
cd studybuddy-14days
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file using `.env.example` as a reference.

For Ollama:

```env
LLM_PROVIDER=ollama
```

For Groq:

```env
LLM_PROVIDER=groq
GROQ_API_KEY=your_groq_api_key
```

Never upload your `.env` file or API keys to GitHub.

### 6. Run the application

```bash
python main.py
```

For local Ollama usage, make sure Ollama is installed and the required model is available:

```bash
ollama pull qwen2.5:1.5b
```

## GitHub Repository

[StudyBuddy – 14-Day AI Challenge](https://github.com/Sallavuddin-Bongu/studybuddy-14days)

## Learning Journey

This project is being developed step by step as part of a 14-Day AI Challenge.

Each day focuses on learning a new AI concept and implementing it through practical coding.

**More features and improvements coming soon!**

#GenerativeAI #Python #LangChain #Pydantic #AIProjects #BuildInPublic