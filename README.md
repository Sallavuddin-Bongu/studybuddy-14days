# StudyBuddy – AI-Powered Learning Assistant

An AI-powered learning assistant built as part of a 14-Day AI Challenge. StudyBuddy helps students understand academic topics, summarize learning materials, generate revision notes, and improve their learning experience using Large Language Models (LLMs).

## Project Goals

- Explain complex topics in simple language.
- Generate summaries and revision notes.
- Create quizzes and practice questions.
- Answer questions using learning materials.
- Explore LLMs, prompt engineering, and AI workflows.

## Tech Stack

- Python
- LangChain
- Gemini API
- Groq API
- Ollama
- Git and GitHub

## Repository Structure

```text
studybuddy-14days/
│
├── daily/
│   ├── day01.md
│   ├── day02.md
│   ├── day03.md
│   └── day04.md
│
├── data/
│   └── sources.md
│
├── studybuddy/
│   ├── __init__.py
│   ├── llm.py
│   └── chains.py
│
├── .env.example
├── .gitignore
├── main.py
├── requirements.txt
└── README.md
```

## 14-Day Challenge Progress

### Day 1 – Understanding AI and LLMs
- Learned the differences between AI, ML, DL, and Generative AI.
- Explored how Large Language Models work.
- Performed an AI hallucination experiment.
- Created the public GitHub repository.
- Documented learning resources.

### Day 2 – Connecting to an LLM
- Connected StudyBuddy to the Gemini API.
- Used environment variables to protect API keys.
- Experimented with different system prompts:
  - Patient Teacher
  - Strict Examiner
  - Cricket Friend
- Explored how system prompts influence AI responses.

### Day 3 – Comparing LLM Providers
- Integrated Groq and Ollama.
- Tested different models:
  - Groq Large: `openai/gpt-oss-120b`
  - Groq Small: `openai/gpt-oss-20b`
  - Ollama Local: `qwen2.5:1.5b`
- Compared response quality and execution speed.

| Model | Average Response Time | Quality |
|---|---:|---:|
| Groq Large | 2.09 seconds | 5/5 |
| Groq Small | 1.53 seconds | 5/5 |
| Ollama Local | 26.52 seconds | 4/5 |

**Selected Model:** Groq Small, based on the fastest average response time and a 5/5 quality rating in my tests.

### Day 4 – Building LLM Chains
- Built `explain_chain` using LangChain.
- Built `study_chain` as a two-step workflow.
- Used `ChatPromptTemplate`, `RunnableLambda`, and `RunnablePassthrough`.
- Used `.batch()` to process multiple academic topics.
- Generated three revision points from each explanation.

**Topics Tested:**
1. Neural Networks
2. Operating Systems
3. Database Management Systems

**Workflow:**

```text
Input Topic
    |
    v
Explain Chain
    |
    v
Generate Explanation
    |
    v
Revision Chain
    |
    v
Three Revision Points
```

**Key Learning:** A workflow follows predefined steps, whereas an agent can decide which actions and tools to use based on the task.

## Setup and Installation

### 1. Clone the repository

```bash
git clone https://github.com/Sallavuddin-Bongu/studybuddy-14days.git
cd studybuddy-14days
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment (Windows)

```powershell
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Copy `.env.example` to `.env` and add your API keys.

Never upload your `.env` file to GitHub.

### 6. Run the project

```bash
python main.py
```

## Learning Outcomes

- Understanding LLM fundamentals.
- Connecting multiple LLM providers.
- Prompt engineering and system messages.
- Comparing model performance.
- Building reusable LangChain workflows.
- Using Git and GitHub for project development.

## Developer

**B. Sallavuddin**

B.Tech – Computer Science and Engineering (Data Science)

GitHub: [Sallavuddin-Bongu](https://github.com/Sallavuddin-Bongu)

## Challenge Progress

**Completed: Day 1 – Day 4**

More updates coming as the StudyBuddy project develops!